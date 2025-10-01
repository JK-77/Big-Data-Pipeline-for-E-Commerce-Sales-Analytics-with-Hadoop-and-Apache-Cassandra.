# 🚀 How to Run the Project - SUPER EASY!

## 🎯 **ONE COMMAND TO RUN EVERYTHING:**

```bash
./run_project_easy.sh
```

That's it! This single command will:
- ✅ Check if Cassandra is running (start it if needed)
- ✅ Process all your sales data
- ✅ Store results in Cassandra database
- ✅ Show comprehensive business insights
- ✅ Display beautiful formatted results

## 🚀 **Alternative Super Quick Method:**

```bash
./START.sh
```

This is even simpler - just runs the core analysis steps.

## 📋 **What You'll See:**

After running either command, you'll get:
- 📊 Complete product sales analysis
- 🌍 Regional performance metrics  
- 🏆 Top 5 best-selling products
- 💡 Key business insights
- 📈 Total revenue and statistics

## 🔧 **If Something Goes Wrong:**

### If Cassandra isn't running:
```bash
cassandra -f &
```

### If you get permission errors:
```bash
chmod +x *.sh
```

### To stop everything:
```bash
pkill -f cassandra
```

## 🎉 **That's It!**

Your project is **100% ready to run** with just one command!

**Just type: `./run_project_easy.sh` and watch the magic happen! ✨**
