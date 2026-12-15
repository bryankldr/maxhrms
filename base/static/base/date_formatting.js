var DateFormattingUtility = DateFormattingUtility || class DateFormattingUtility {
    constructor() {
        // Default date format
        this.dateFormat = 'MMM. D, YYYY';
    }

    setDateFormat(format) {
        // Save the selected format to localStorage
        localStorage.setItem('selectedDateFormat', format);
        this.dateFormat = format;
    }

    getFormattedDate(date) {
        // var specificDate = date; // Your specific date in YYYY-MM-DD format
        // var now = moment(specificDate);
        // // console.log('LANGUAGAE DATE')
        // // console.log(now.format('LL')); // Output will be the formatted date for the specific date you provided

        if (localStorage.getItem('selectedDateFormat')){

        }
        else{
            function fetchData(callback) {

                $.ajax({
                    url: '/settings/get-date-format/',
                    method: 'GET',
                    data: { csrfmiddlewaretoken: getCookie('csrftoken') },
                    success: function(response) {
                        var date_format = response.selected_format;

                        // Call the callback function and pass the value of 'date_format'
                        callback(date_format);
                    },
                });
            }

            // Use the fetchData function with a callback
            fetchData(function(date_format) {

                // If any date format is found setting it to the local storage.
                if(date_format){
                    localStorage.setItem('selectedDateFormat', date_format);

                }
                // Setting a default date format MMM. D, YYYY
                else{
                    localStorage.setItem('selectedDateFormat', 'MMM. D, YYYY');
                }
            });

        }
        // Use the stored date format
        const storedDateFormat = localStorage.getItem('selectedDateFormat') || 'MMM. D, YYYY';


        // Preprocess the date string based on the selected format
        let processedDate = date;
        if (storedDateFormat === 'DD-MM-YYYY') {
            processedDate = date.replace(/(\d{2})-(\d{2})-(\d{4})/, '$3-$2-$1');
        } else if (storedDateFormat === 'DD.MM.YYYY') {
            processedDate = date.replace(/(\d{2})\.(\d{2})\.(\d{4})/, '$3-$2-$1');
        } else if (storedDateFormat === 'DD/MM/YYYY') {
            processedDate = date.replace(/(\d{2})\/(\d{2})\/(\d{4})/, '$3-$2-$1');
        }

        // Django renders dates in the active language (e.g. "9 Des. 2026"),
        // but moment() only parses English month names -- translate the
        // Indonesian ones first or the result is "Invalid date".
        const idMonths = {
            januari: 'Jan', februari: 'Feb', maret: 'Mar', april: 'Apr',
            mei: 'May', juni: 'Jun', juli: 'Jul', agustus: 'Aug',
            september: 'Sep', oktober: 'Oct', november: 'Nov', desember: 'Dec',
            jan: 'Jan', feb: 'Feb', mar: 'Mar', apr: 'Apr',
            agu: 'Aug', okt: 'Oct', des: 'Dec'
        };
        processedDate = processedDate.replace(
            /\b(Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember|Jan|Feb|Mar|Apr|Agu|Okt|Des)\b\.?/gi,
            function (match) {
                var key = match.replace(/\./g, '').toLowerCase();
                return idMonths[key] || match;
            }
        );

        // Format the processed date using moment.js
        const formattedDate = moment(processedDate).format(storedDateFormat);

        return formattedDate;
    }


}

// Create an instance of the utility
var dateFormatter = dateFormatter || new DateFormattingUtility();

// Retrieve the selected date format from localStorage
var storedDateFormat = localStorage.getItem('selectedDateFormat');

if (storedDateFormat) {
    // If a date format is stored, set it in the utility
    dateFormatter.setDateFormat(storedDateFormat);
}
